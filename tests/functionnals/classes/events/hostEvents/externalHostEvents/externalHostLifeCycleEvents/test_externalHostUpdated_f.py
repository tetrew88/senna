"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostUpdated
    target = ExternalHostTarget()
