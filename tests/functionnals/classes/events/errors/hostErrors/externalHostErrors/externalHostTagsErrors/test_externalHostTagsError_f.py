"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostTagsErrors.externalHostTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostTagsError
    target = ExternalHostTarget()
