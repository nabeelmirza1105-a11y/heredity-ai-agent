import csv
import itertools
import sys

PROBS = {

    # Unconditional probabilities for having gene
    "gene": {
        2: 0.01,
        1: 0.03,
        0: 0.96
    },

    "trait": {

        # Probability of trait given two copies of gene
        2: {
            True: 0.65,
            False: 0.35
        },

        # Probability of trait given one copy of gene
        1: {
            True: 0.56,
            False: 0.44
        },

        # Probability of trait given no gene
        0: {
            True: 0.01,
            False: 0.99
        }
    },

    # Mutation probability
    "mutation": 0.01
}


def main():

    # Check for proper usage
    if len(sys.argv) != 2:
        sys.exit("Usage: python heredity.py data.csv")
    people = load_data(sys.argv[1])

    # Keep track of gene and trait probabilities for each person
    probabilities = {
        person: {
            "gene": {
                2: 0,
                1: 0,
                0: 0
            },
            "trait": {
                True: 0,
                False: 0
            }
        }
        for person in people
    }

    # Loop over all sets of people who might have the trait
    names = set(people)
    for have_trait in powerset(names):

        # Check if current set of people violates known information
        fails_evidence = any(
            (people[person]["trait"] is not None and
             people[person]["trait"] != (person in have_trait))
            for person in names
        )
        if fails_evidence:
            continue

        # Loop over all sets of people who might have the gene
        for one_gene in powerset(names):
            for two_genes in powerset(names - one_gene):

                # Update probabilities with new joint probability
                p = joint_probability(people, one_gene, two_genes, have_trait)
                update(probabilities, one_gene, two_genes, have_trait, p)

    # Ensure probabilities sum to 1
    normalize(probabilities)

    # Print results
    for person in people:
        print(f"{person}:")
        for field in probabilities[person]:
            print(f"  {field.capitalize()}:")
            for value in probabilities[person][field]:
                p = probabilities[person][field][value]
                print(f"    {value}: {p:.4f}")


def load_data(filename):
    """
    Load gene and trait data from a file into a dictionary.
    File assumed to be a CSV containing fields name, mother, father, trait.
    mother, father must both be blank, or both be valid names in the CSV.
    trait should be 0 or 1 if trait is known, blank otherwise.
    """
    data = dict()
    with open(filename) as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row["name"]
            data[name] = {
                "name": name,
                "mother": row["mother"] or None,
                "father": row["father"] or None,
                "trait": (True if row["trait"] == "1" else
                          False if row["trait"] == "0" else None)
            }
    return data


def powerset(s):
    """
    Return a list of all possible subsets of set s.
    """
    s = list(s)
    return [
        set(s) for s in itertools.chain.from_iterable(
            itertools.combinations(s, r) for r in range(len(s) + 1)
        )
    ]


def joint_probability(people, one_gene, two_genes, have_trait):
    """
    Compute and return a joint probability.

    The probability returned should be the probability that
    * everyone in `one_gene` has one copy of the gene, and
    * everyone in `two_genes` has two copies of the gene, and
    * everyone not in `one_gene` or `two_genes` has no copies, and
    * everyone in `have_trait` has the trait, and
    * everyone not in `have_trait` does not have the trait.
    """
    def copies(name):
        if name in two_genes:
            return 2
        elif name in one_gene:
            return 1
        return 0

    def p_pass(parent):
        n = copies(parent)
        if n == 2:
            return 1 - PROBS["mutation"]
        elif n == 1:
            return 0.5
        return PROBS["mutation"]

    joint = 1.0

    for name in people:
        person = people[name]
        num = copies(name)

        # Probability of this person's number of gene copies.
        mother = person["mother"]
        father = person["father"]
        if not mother and not father:
            p_gene = PROBS["gene"][num]
        else:
            from_mother = p_pass(mother)
            from_father = p_pass(father)
            if num == 0:
                p_gene = (1 - from_mother) * (1 - from_father)
            elif num == 1:
                p_gene = (
                    from_mother * (1 - from_father)
                    + (1 - from_mother) * from_father
                )
            else:
                p_gene = from_mother * from_father

        # Probability of this person's trait.
        has_trait = name in have_trait
        p_trait = PROBS["trait"][num][has_trait]

        joint *= p_gene * p_trait

    return joint


def update(probabilities, one_gene, two_genes, have_trait, p):
    """Add to `probabilities` a new joint probability `p`."""
    for name in probabilities:
        # Update gene distribution.
        if name in two_genes:
            probabilities[name]["gene"][2] += p
        elif name in one_gene:
            probabilities[name]["gene"][1] += p
        else:
            probabilities[name]["gene"][0] += p

        # Update trait distribution.
        if name in have_trait:
            probabilities[name]["trait"][True] += p
        else:
            probabilities[name]["trait"][False] += p


def normalize(probabilities):
    """Normalize each probability distribution so it sums to 1."""
    for name in probabilities:
        for kind in ("gene", "trait"):
            total = sum(probabilities[name][kind].values())
            if total != 0:
                for value in probabilities[name][kind]:
                    probabilities[name][kind][value] /= total


if __name__ == "__main__":
    main()
