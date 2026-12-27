"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostMetadataErrors.failedUpdateHostDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHostDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHostDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHostDescription
    target = HostTarget()
