"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostMetadataErrors.failedUpdateHostSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHostSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHostSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHostSourceName
    target = HostTarget()
