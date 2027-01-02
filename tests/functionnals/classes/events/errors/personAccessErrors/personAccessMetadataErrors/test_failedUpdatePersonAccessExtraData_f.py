"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessMetadataErrors.failedUpdatePersonAccessExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonAccessExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonAccessExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonAccessExtraData
    target = PersonAccessTarget()
