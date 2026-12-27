"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.externalHostExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostExpiredError
    target = ExternalHostTarget()
