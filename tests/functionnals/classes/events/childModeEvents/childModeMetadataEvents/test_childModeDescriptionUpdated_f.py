"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeMetadataEvents.childModeDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeDescriptionUpdated
    target = ChildModeTarget()
