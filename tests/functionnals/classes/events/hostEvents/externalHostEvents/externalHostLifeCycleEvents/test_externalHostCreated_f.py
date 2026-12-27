"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostCreated
    target = ExternalHostTarget()
