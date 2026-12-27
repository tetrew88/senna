"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramSerializationErrors.failedSerializeRam import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeRam_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeRam

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeRam
    target = RamTarget()
