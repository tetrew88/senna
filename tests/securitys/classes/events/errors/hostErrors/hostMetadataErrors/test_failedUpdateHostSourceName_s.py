"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostMetadataErrors.failedUpdateHostSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHostSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHostSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHostSourceName
    target = HostTarget()
