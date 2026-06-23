from sklearn.metrics.pairwise import cosine_similarity
from app.embeddings import get_embedding
from app.routes import ROUTES

class SemanticRouter:

    def __init__(self):
        self.route_embeddings = {}

        for route, examples in ROUTES.items():
            self.route_embeddings[route] = [
                get_embedding(ex) 
                for ex in examples
            ]

    def route(self, user_input):
        query_embedding = get_embedding(user_input)

        best_route = None
        best_score = -1

        for route, embeddings in self.route_embeddings.items():

            for emb in embeddings:
                score = cosine_similarity(
                    [query_embedding], 
                    [emb]
                )[0][0]
                
                if score > best_score:
                    best_score = score
                    best_route = route
        
        return {
            "route": best_route,
            "score": float(best_score)
        }
        
