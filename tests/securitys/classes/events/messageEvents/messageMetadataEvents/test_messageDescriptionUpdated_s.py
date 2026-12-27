"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageMetadataEvents.messageDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageDescriptionUpdated
    target = MessageTarget()
