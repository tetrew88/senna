"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostCreated
    target = ExternalHostTarget()
