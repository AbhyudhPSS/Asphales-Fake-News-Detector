"""Test script to run the verifier with sample headlines."""

from verifier import verify_headline

if __name__ == "__main__":
    # Test with multiple sample headlines
    test_headlines = [
        "Scientists discover new planet in habitable zone",
        "Breaking: Major breakthrough in cancer research",
        "YOU WON'T BELIEVE what happened next! This will shock you!!"
    ]
    
    for test_headline in test_headlines:
        print(f"\n{'='*70}")
        print(f"Verifying headline: '{test_headline}'")
        print(f"{'='*70}\n")
        
        result = verify_headline(test_headline)
        
        print(f"\nVerification Result:")
        print(f"  Label: {result['label']}")
        print(f"  Score: {result['score']:.2f}")
        print(f"  Explanation: {result['explanation']}")
        
        if result.get('article_links'):
            print(f"\n  Article Links:")
            for i, link in enumerate(result['article_links'], 1):
                print(f"    {i}. {link}")
        
        if result.get('breakdown'):
            print(f"\n  Score Breakdown:")
            print(f"    Semantic Similarity: {result['breakdown']['semantic_similarity']:.2f}")
            print(f"    Source Credibility: {result['breakdown']['source_credibility']:.2f}")
            print(f"    Clickbait Score: {result['breakdown']['clickbait']:.2f}")
            print(f"    Clickbait Inverted: {result['breakdown']['clickbait_inverted']:.2f}")
