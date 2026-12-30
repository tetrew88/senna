"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageAttributeNotConform
    target = ElementStorageTarget()