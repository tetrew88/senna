"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientMetadataEvents.networkClientExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientExtraDataUpdated
    target = NetworkClientTarget()
