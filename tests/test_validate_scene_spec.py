import copy
import unittest
from scripts.validate_scene_spec import check

BASE = {
    'scene':'social-video', 'output_intent':'generate', 'audience':'internal', 'language':'zh',
    'canvas':{'width':1920,'height':1080,'unit':'px','ratio':'16:9'},
    'brand':{'logo_variant':'brand-red','logo_position':'top-right','logo_min_height':'80px',
             'logo_clearspace':'D-arc','font':'MiSans VF'},
    'grid':{'columns':8,'margin':'64px','gutter':'24px'},
    'color':{'background':'#FFFFFF','text_primary':'#0F0F0F','brand':'#E1262B','error':'#B91C2C'},
    'typography':[{'role':'title','size':'40px'}],
    'modules':[{'id':'hero-title','type':'text'}],
    'validation':{'logo':'pending','font':'pending','grid':'pending','color':'pending',
                  'contrast':'pending','text_fit':'pending'}
}

class ValidationBoundary(unittest.TestCase):
    def test_declared_spec_is_not_artwork_approval(self):
        result = check(BASE)
        self.assertEqual(result['status'], 'PASS_WITH_WARNINGS')
        self.assertFalse(result['artwork_verified'])

    def test_empty_layout_cannot_pass(self):
        spec = copy.deepcopy(BASE)
        spec['typography'] = []
        spec['modules'] = []
        self.assertEqual(check(spec)['status'], 'FAIL')

    def test_bad_dimensions_and_logo_fail(self):
        spec = copy.deepcopy(BASE)
        spec['canvas']['ratio'] = '4:3'
        spec['brand']['logo_min_height'] = '12px'
        self.assertEqual(check(spec)['status'], 'FAIL')

    def test_failed_declared_check_cannot_pass(self):
        spec = copy.deepcopy(BASE)
        spec['validation']['logo'] = 'fail'
        self.assertEqual(check(spec)['status'], 'FAIL')

if __name__ == '__main__': unittest.main()
