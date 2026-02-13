from stackOverflow.stackoverflow import StackOverFlow
from stackOverflow.voteTypes import VoteType

def main():
    print("Initializing StackOverflow System...")
    so = StackOverFlow()

    # Create users
    alice = so.addUser("Alice", "alice@example.com")
    bob = so.addUser("Bob", "bob@example.com")
    charlie = so.addUser("Charlie", "charlie@example.com")

    print(f"Users created: {alice._name}, {bob._name}, {charlie._name}")

    # Alice asks a question
    q1 = so.askQuestion(alice, "How to learn Python?", "I want to learn Python effectively.", ["python", "learning"])
    print(f"Alice asked: {q1.title} (Tags: {q1.tags})")

    # Bob answers
    a1 = so.answerQuestion(bob, q1, "Read the official docs and practice.")
    print(f"Bob answered: {a1.content}")

    # Charlie upvotes the question
    q1.addVote(VoteType.UPVOTE)
    print(f"Question votes: {q1.vote}")

    # Alice upvotes Bob's answer
    a1.addVote(VoteType.UPVOTE)
    print(f"Answer votes: {a1.vote}")

    # Check Reputation
    print(f"Alice's Reputation: {alice.reputation} (Expected 0 as she only asked/voted)")
    print(f"Bob's Reputation: {bob.reputation} (Expected 10 for answer upvote)")
    print(f"Charlie's Reputation: {charlie.reputation} (Expected 0)")
    # Wait, asking question updates reputation? No, only voting ON it updates AUTHOR's reputation.
    # Alice asked q1. Charlie upvoted q1. So Alice should get +5.
    print(f"Alice's Reputation (corrected): {alice.reputation} (Expected 5 via Charlie's upvote on her question)")

    # Search
    print("\nSearching for 'python':")
    results = so.search("python")
    for q in results:
        print(f"Found: {q.title}")

    print("\nSearching for Bob's answers (feature not directly in search but via user):")
    # verification of reputation logic or other features could go here if implemented

if __name__ == "__main__":
    main()
