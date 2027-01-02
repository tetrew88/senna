"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeMetadataEvents.childModeSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeSourceNameUpdated
    target = ChildModeTarget()
