"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageAttributeNotConform
    target = SystemStockageTarget()
