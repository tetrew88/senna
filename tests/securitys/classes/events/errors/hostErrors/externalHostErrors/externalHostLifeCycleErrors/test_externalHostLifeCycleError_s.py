"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.externalHostLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostLifeCycleError
    target = ExternalHostTarget()
