"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostTagsErrors.failedUpdateExternalHostTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateExternalHostTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateExternalHostTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateExternalHostTags
    target = ExternalHostTarget()
