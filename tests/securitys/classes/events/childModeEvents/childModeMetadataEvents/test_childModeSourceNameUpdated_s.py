"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeMetadataEvents.childModeSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeSourceNameUpdated
    target = ChildModeTarget()
