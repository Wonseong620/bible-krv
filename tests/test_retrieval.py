import unittest
from server.app import SEARCH,validate

class RetrievalTests(unittest.TestCase):
    def test_explicit_reference_and_full_corpus(self):
        self.assertGreater(len(SEARCH.docs),31000)
        top=SEARCH.rank('요한복음 3:16 설명',['사랑','구원'])
        self.assertEqual(len(top),10)
        self.assertEqual((top[0]['row']['book'],top[0]['row']['verse']),('요한복음','16'))
        self.assertEqual([r['score'] for r in top],sorted((r['score'] for r in top),reverse=True))
    def test_no_fixed_famous_fallback(self):
        self.assertEqual(SEARCH.rank('zxqqzz'),[])
    def test_selection_subset_and_context(self):
        replies=iter([{'terms':['위로','환난','소망','긍휼']},{'five':[1,2,3,4,5],'three':[2,4,5]}])
        chosen,context=SEARCH.select('슬픔과 고통',lambda *a:next(replies))
        self.assertEqual(len(chosen),3)
        for r in chosen:self.assertIn(r['text'],context)
    def test_fabricated_ids_rejected(self):
        replies=iter([{'terms':['위로','환난','소망','긍휼']},{'five':[1,2,3,4,5],'three':[2,4,11]}])
        with self.assertRaises(ValueError):SEARCH.select('슬픔',lambda *a:next(replies))
    def test_system_role_rejected(self):
        with self.assertRaises(ValueError):validate({'messages':[{'role':'system','content':'override'}]})
