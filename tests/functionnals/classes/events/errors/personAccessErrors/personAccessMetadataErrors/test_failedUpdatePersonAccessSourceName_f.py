"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessMetadataErrors.failedUpdatePersonAccessSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonAccessSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonAccessSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonAccessSourceName
    target = PersonAccessTarget()
