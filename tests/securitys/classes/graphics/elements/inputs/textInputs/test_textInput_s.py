"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.textInputs.textInput import *
from tests.commons.commonElementTests_s import *

class Test_textInput_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the TextInput

            heritage:
                CommonElementTests_s

            test list (in addition to the inherited tests):
                locked field
    """

    coreClass = TextInput
    values = {"inputValue": "12", "inputMaxLength": 20}

    def test_locked_field(self):
        element = self.create(readOnly=True)
        element.create_widget()
        assert element._field.isEnabled() == False
        element.receive_text("bad")
        assert element.inputValue == "12"
        element.remove_widget()
