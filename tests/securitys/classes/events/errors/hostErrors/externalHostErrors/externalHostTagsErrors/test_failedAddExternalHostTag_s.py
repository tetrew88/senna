"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostTagsErrors.failedAddExternalHostTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddExternalHostTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddExternalHostTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddExternalHostTag
    target = ExternalHostTarget()
