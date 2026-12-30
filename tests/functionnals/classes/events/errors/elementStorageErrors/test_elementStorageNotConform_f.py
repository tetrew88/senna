"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageNotConform
    target = ElementStorageTarget()