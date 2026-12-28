"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessTagsErrors.failedRemoveExternalProcessTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveExternalProcessTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveExternalProcessTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveExternalProcessTag
    target = ExternalProcessTarget()
