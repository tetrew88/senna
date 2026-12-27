"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientMetadataEvents.networkClientSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientSourceNameUpdated
    target = NetworkClientTarget()
