"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessMetadataErrors.failedUpdatePersonAccessDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonAccessDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonAccessDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonAccessDescription
    target = PersonAccessTarget()
