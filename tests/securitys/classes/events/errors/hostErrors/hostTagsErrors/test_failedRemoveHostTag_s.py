"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostTagsErrors.failedRemoveHostTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveHostTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveHostTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveHostTag
    target = HostTarget()
