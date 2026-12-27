"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostUpdated
    target = ExternalHostTarget()
