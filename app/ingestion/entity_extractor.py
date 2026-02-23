import spacy

nlp = spacy.load("en_core_web_sm")

def extract_entities_relations(text):
    doc = nlp(text)

    entities = [(ent.text, ent.label_) for ent in doc.ents]

    relations = []
    for token in doc:
        if token.dep_ == "ROOT":
            subject = [w for w in token.lefts if w.dep_ in ("nsubj", "nsubjpass")]
            object_ = [w for w in token.rights if w.dep_ in ("dobj", "pobj")]
            
            if subject and object_:
                relations.append((subject[0].text, token.text, object_[0].text))

    return entities, relations