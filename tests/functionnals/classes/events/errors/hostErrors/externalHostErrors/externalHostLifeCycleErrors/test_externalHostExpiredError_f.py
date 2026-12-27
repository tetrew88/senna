"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.externalHostExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostExpiredError
    target = ExternalHostTarget()
