"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostTagsEvents.externalHostTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostTagAdded
    target = ExternalHostTarget()
