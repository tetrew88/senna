"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostTagsErrors.failedRemoveExternalHostTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveExternalHostTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveExternalHostTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveExternalHostTag
    target = ExternalHostTarget()
