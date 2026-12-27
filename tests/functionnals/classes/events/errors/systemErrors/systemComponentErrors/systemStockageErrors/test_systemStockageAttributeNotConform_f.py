"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageAttributeNotConform
    target = SystemStockageTarget()
