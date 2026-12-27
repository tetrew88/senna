"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostTagsErrors.failedUpdateHostTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHostTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHostTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHostTags
    target = HostTarget()
