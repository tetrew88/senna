"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostTagsErrors.failedUpdateHostTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHostTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHostTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHostTags
    target = HostTarget()
