"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessTagsErrors.failedUpdateExternalProcessTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateExternalProcessTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateExternalProcessTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateExternalProcessTags
    target = ExternalProcessTarget()
