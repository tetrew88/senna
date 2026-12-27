"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostTagsErrors.failedAddHostTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddHostTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddHostTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddHostTag
    target = HostTarget()
