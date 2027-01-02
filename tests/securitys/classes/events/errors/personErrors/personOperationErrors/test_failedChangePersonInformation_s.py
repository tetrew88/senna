"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personOperationErrors.failedChangePersonInformation import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangePersonInformation_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangePersonInformation

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangePersonInformation
    target = PersonTarget()
