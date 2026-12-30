"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageNotConform
    target = ElementStorageTarget()