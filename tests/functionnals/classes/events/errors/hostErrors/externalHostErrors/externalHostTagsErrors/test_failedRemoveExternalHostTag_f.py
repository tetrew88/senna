"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostTagsErrors.failedRemoveExternalHostTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveExternalHostTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveExternalHostTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveExternalHostTag
    target = ExternalHostTarget()
