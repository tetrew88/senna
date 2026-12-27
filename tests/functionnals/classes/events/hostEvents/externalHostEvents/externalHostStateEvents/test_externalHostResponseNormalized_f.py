"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostResponseNormalized import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostResponseNormalized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostResponseNormalized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostResponseNormalized
    target = ExternalHostTarget()
