"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemExtraDataUpdated
    target = SystemTarget()
