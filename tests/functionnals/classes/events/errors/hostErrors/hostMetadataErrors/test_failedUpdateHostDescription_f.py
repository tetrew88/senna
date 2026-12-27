"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostMetadataErrors.failedUpdateHostDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHostDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHostDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHostDescription
    target = HostTarget()
