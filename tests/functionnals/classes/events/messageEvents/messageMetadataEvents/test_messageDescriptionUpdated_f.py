"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageMetadataEvents.messageDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageDescriptionUpdated
    target = MessageTarget()
