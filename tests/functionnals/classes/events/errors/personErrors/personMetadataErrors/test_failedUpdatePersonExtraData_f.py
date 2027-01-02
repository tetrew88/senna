"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personMetadataErrors.failedUpdatePersonExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonExtraData
    target = PersonTarget()
