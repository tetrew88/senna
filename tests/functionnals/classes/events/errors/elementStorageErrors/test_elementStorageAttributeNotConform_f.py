"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageAttributeNotConform
    target = ElementStorageTarget()