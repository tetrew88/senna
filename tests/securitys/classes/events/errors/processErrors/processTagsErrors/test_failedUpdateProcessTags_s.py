"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processTagsErrors.failedUpdateProcessTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProcessTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProcessTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProcessTags
    target = ProcessTarget()
