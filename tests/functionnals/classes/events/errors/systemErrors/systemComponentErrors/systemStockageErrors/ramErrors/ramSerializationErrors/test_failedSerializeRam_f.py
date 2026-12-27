"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramSerializationErrors.failedSerializeRam import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeRam_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeRam

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeRam
    target = RamTarget()
