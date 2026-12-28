"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessMetadataEvents.sennaProcessMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessMetadataEvent
    target = SennaProcessTarget()
