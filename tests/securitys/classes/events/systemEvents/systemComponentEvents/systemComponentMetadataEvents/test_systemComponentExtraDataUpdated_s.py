"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentExtraDataUpdated
    target = SystemComponentTarget()
