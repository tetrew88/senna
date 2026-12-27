"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostMetadataErrors.failedUpdateHostIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHostIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHostIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHostIdentity
    target = HostTarget()
