"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personOperationErrors.failedChangePersonInformation import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangePersonInformation_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangePersonInformation

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangePersonInformation
    target = PersonTarget()
