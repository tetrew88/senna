"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedUpdateSystemIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemIdentity
    target = SystemTarget()
