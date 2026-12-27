"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostMetadataErrors.failedUpdateHostIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHostIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHostIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHostIdentity
    target = HostTarget()
