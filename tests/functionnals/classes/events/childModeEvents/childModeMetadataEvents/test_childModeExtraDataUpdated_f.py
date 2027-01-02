"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeMetadataEvents.childModeExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeExtraDataUpdated
    target = ChildModeTarget()
