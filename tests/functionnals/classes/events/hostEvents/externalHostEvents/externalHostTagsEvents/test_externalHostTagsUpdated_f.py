"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostTagsEvents.externalHostTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostTagsUpdated
    target = ExternalHostTarget()
