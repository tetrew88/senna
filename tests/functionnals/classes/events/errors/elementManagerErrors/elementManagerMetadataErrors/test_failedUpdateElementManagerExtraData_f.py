"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerMetadataErrors.failedUpdateElementManagerExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateElementManagerExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateElementManagerExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateElementManagerExtraData
    target = ElementManagerTarget()