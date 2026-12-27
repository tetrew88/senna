"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostMetadataErrors.failedUpdateHostExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHostExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHostExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHostExtraData
    target = HostTarget()
