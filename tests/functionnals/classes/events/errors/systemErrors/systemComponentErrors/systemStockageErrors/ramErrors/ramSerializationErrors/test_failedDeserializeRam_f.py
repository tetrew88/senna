"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramSerializationErrors.failedDeserializeRam import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeRam_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeRam

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeRam
    target = RamTarget()
