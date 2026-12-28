"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationMetadataErrors.failedUpdateApplicationDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateApplicationDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateApplicationDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateApplicationDescription
    target = ApplicationTarget()
