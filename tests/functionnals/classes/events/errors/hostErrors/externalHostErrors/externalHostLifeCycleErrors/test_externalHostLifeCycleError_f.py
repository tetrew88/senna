"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.externalHostLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostLifeCycleError
    target = ExternalHostTarget()
