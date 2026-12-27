"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostTagsErrors.externalHostTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostTagsError
    target = ExternalHostTarget()
