"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileMetadataEvents.domicileMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMetadataEvent
    target = DomicileTarget()