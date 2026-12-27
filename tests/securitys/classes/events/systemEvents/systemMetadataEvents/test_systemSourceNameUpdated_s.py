"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemSourceNameUpdated
    target = SystemTarget()
